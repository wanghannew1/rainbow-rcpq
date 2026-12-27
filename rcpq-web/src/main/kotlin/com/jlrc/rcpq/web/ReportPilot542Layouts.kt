package com.jlrc.rcpq.web

/**
 * 单542 T3 杂项读腿七票·四报表 M22 转译正本(四件同文件拼装·承 541 ZkmxLayout 形)。
 * 四件来源 = CCRCPQU33.UNIEAP_REPORT_DEFINE DEFINE BLOB XML dump
 * (work/ddcp542/report_define_<tail>.xml + 布局格属性表 layout_attrs_extract.log +
 * datasets SQL 深解码亲读 define_decode_542.log)·CMP 基准 = 8091 旧引擎浏览器实拍产物
 * m22_ce_ydfqk.html / m22_bo_89d166e1.html / m22_bo_2ce3db7c.html / m22_bo_9e445be4.html。
 * 调用面锚(旧页 JS·读不受限): tdce_cont.js doPrint :143-159(垫付汇总表)·tdbo_cont.js
 * doPrint :285-303(C16 解除证明书)/doPrintSHBZ(C17 生活补助)/doPrintSY(C18 失业登记)。
 * 转译规则同七支先例(541 Layout 头注): 被标题/表头 span 覆盖格不编码(引擎覆盖格不渲染
 * 同形); Border TLRB 四位 verbatim; FontStyle '1'=bold; HoriAlign 1=center/2=right/
 * 0 或缺席=left; VertAlign 1=center/缺席=top; FormatPattern verbatim(fmtNum 非数字原样
 * 同形); Indent verbatim(旧产物 &nbsp;×n 前缀·291 先例); 列宽/行高 verbatim(缺省=引擎
 * 缺省 45pt/15pt·renderGrid 承载); Extend/LeftMaster 不编码(引擎扩展机制由 renderGrid
 * expandBands 承载·调用方按带号挂数据集)。
 * ⭐ExprEval 列名精确匹配(containsKey 无 ignoreCase·:955 实文)→各 DS 别名照布局表达式
 * 引用形逐字同形(2ce3 混合大小写 aac003/AAE005 等·9e4 小写 atc900/aac003 等·89d 大写)。
 * 隐列锚(2ce3 C1/9e4 C2 Visible=false)=ColDef gate="!"(恒隐·EfeLayout 先例), 隐列格
 * 照编码(vis 收缩在 renderGrid)。
 */

/** M22 转译正本·38377d9d(#35 tdce 垫付汇总表·12 列 8 带·数据带 6+合计带 7 双扩展)。 */
object ReportPilotYdfqkLayout {

    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "5", "!"),
        ReportPilotLayout.ColDef(2, "45", null),
        ReportPilotLayout.ColDef(3, "340", null),
        ReportPilotLayout.ColDef(4, "60", null),
        ReportPilotLayout.ColDef(5, null, null),
        ReportPilotLayout.ColDef(6, null, null),
        ReportPilotLayout.ColDef(7, "80", null),
        ReportPilotLayout.ColDef(8, "80", null),
        ReportPilotLayout.ColDef(9, null, null),
        ReportPilotLayout.ColDef(10, null, null),
        ReportPilotLayout.ColDef(11, "200", null),
        ReportPilotLayout.ColDef(12, "70", null)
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
            ReportPilotLayout.CellDef(3, 3, 1, "=select( 'ds4', 'AAA031')", null, "0", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(12, 1, 1, "单位：元", null, "1", "1", null, "0", "0001")),
        4 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 2, "序号", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 2, "所属单位", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 5, 1, "已参保", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, "工伤0.2%", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(9, 1, 2, "垫付金额", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(10, 1, 2, "业务员名称", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(11, 1, 2, "未到账原因", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(12, 1, 2, "预计到账时间", null, "1", "1", null, "1", "1111")),
        5 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(4, 1, 1, "缴费人数", null, "1", "1", null, "1", "1100"),
            ReportPilotLayout.CellDef(5, 1, 1, "缴费合计", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, "补缴人数", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, "补缴合计", null, "1", "1", null, "1", "1010"),
            ReportPilotLayout.CellDef(8, 1, 1, "转款合计", null, "1", "1", null, "1", "1111")),
        6 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATB930')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1', 'XH')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'ATB931')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'PNUM_Z')", "0", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'MNUM_SUM_Z')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'PNUM_B')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds1', 'MNUM_SUM_B')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, "=get( 'ds1', 'MNUM_SUM')", "0.00", "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(9, 1, 1, "=get( 'ds1', 'DFMONEY')", "0.00", "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(10, 1, 1, "=get( 'ds1', 'ZZZ019')", null, "1", "1", null, "0", "1011"),
            ReportPilotLayout.CellDef(11, 1, 1, "=get( 'ds1', 'DFMSG')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, "=get( 'ds1', 'DFTIME')", null, "1", "1", null, "0", "1101")),
        7 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "合计", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=select( 'ds2', 'PNUM_Z')", "0", "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "=select( 'ds2', 'MNUM_SUM_Z')", "0.00", "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=select( 'ds2', 'PNUM_B')", "0.00", "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds2', 'MNUM_SUM_B')", "0.00", "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, "=select( 'ds2', 'MNUM_SUM')", "0.00", "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, "=select( 'ds2', 'DFMONEY')", "0.00", "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "1111")),
        8 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "1000"))
    )

    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        3 to "18", 4 to "20", 5 to "23", 6 to "20", 7 to "20")
}

/** M22 转译正本·89d166e1(C16 tdbo 打印解除证明书·10 列 19 带·ds1 八扩展带 2-7/14/15)。
 *  R7 L1=隐锚格(列 C1 Visible=false 宽 30pt=gate "!"·定义 XML ColGroup 亲读);
 *  8 个含 Extend 锚带全挂 ds1 单行(TddxPrint2 四扩展带同形先例)。 */
object ReportPilotJcldLayout {

    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "30", "!"),
        ReportPilotLayout.ColDef(2, null, null),
        ReportPilotLayout.ColDef(3, "62", null),
        ReportPilotLayout.ColDef(4, "50", null),
        ReportPilotLayout.ColDef(5, "50", null),
        ReportPilotLayout.ColDef(6, "50", null),
        ReportPilotLayout.ColDef(7, null, null),
        ReportPilotLayout.ColDef(8, null, null),
        ReportPilotLayout.ColDef(9, null, null),
        ReportPilotLayout.ColDef(10, null, null)
    )

    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 9, 1, "解除（终止）劳动合同证明书", null, "1", "1", "18", "1", "0001")),
        2 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "姓   名", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(4, 3, 1, "=select( 'ds1', 'AAC003')", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(7, 2, 1, "性   别", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(9, 2, 1, "=select( 'ds1', 'AAC004')", null, "1", "1", "11", "0", "1111")),
        3 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "身份证号码", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(4, 7, 1, "=select( 'ds1', 'AAC002')", null, "1", "1", "11", "0", "1111")),
        4 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "劳动合同起止日期", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(4, 7, 1, "=select( 'ds1', 'ATC90C')", null, "1", "1", "11", "0", "1111")),
        5 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "到本单位时间", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(4, 3, 1, "=select( 'ds1', 'ATC90B')", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(7, 2, 1, "工作岗位", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(9, 2, 1, "=select( 'ds1', 'ATC908')", null, "1", "1", "11", "0", "1111")),
        6 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "支付经济补偿金（元）", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(4, 7, 1, "=select( 'ds1', 'ATC90O')", null, "1", "1", "11", "0", "1111")),
        7 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ZZID')", null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "解除（终止）劳动合同原因", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(4, 3, 1, "=get( 'ds1', 'ATC90K')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(7, 2, 1, "解除（终止）劳动合同日期", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(9, 2, 1, "=get( 'ds1', 'ATC90I_DATE')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000")),
        8 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 3, "其他需要证明的情况", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1010"),
            ReportPilotLayout.CellDef(4, 7, 1, "1.是否欠发工资及偿还情况：         无          ", null, "0", "1", "11", "0", "1111", 2)),
        9 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(4, 7, 1, "2.是否欠缴社会保险费及补缴情况：      无       ", null, "0", "1", "11", "0", "1111", 2)),
        10 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(4, 7, 1, "3.拖欠其他债务及偿还情况：           无        ", null, "0", "1", "11", "0", "1111", 2)),
        11 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 5, 1, "单位意见及盖章:", null, "0", "1", "11", "1", "1110"),
            ReportPilotLayout.CellDef(7, 2, 1, "本人签字：", null, "1", "1", "11", "1", "1010"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", "11", "0", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", "11", "0", "1000")),
        12 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 5, 2, null, null, "1", "1", "11", "0", "0110"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", "11", "0", "0100"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", "11", "0", "0000")),
        13 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", "11", "0", "0100"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", "11", "0", "0000")),
        14 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "经办人签名：", null, "0", "1", "11", "1", "0100"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(4, 3, 1, "=select( 'ds1', 'BAE019')", null, "1", "1", "11", "0", "0010"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", "11", "0", "0100"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", "11", "0", "0000")),
        15 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", "11", "0", "0001"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", "11", "0", "0001"),
            ReportPilotLayout.CellDef(4, 3, 1, "=select( 'ds1', 'BAE036')", null, "1", "1", "11", "0", "0011"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", "11", "0", "0101"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", "11", "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", "11", "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", "11", "0", "0001")),
        16 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 9, 1, "注：1.劳动合同起止日期：指劳动关系双方签订的最后一份劳动合同的起止日期。", null, "0", "1", "11", "0", "1000")),
        17 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 9, 1, "2. 解除（终止）劳动合同原因可选填职工个人原因、双方协商一致单位提出解除、双方协商一致本人", null, "0", "1", "11", "0", "0000")),
        18 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 9, 1, "提出解除、劳动合同到期单位提出不续签、劳动合同到期本人提出不续签、违反单位规章制度、工作调", null, "0", "1", "11", "0", "0000")),
        19 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 9, 1, "转、退休、死亡等。", null, "0", "1", "11", "0", "0000"))
    )

    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        1 to "45", 2 to "35", 3 to "35", 4 to "35", 5 to "35", 6 to "35", 7 to "35",
        8 to "25", 9 to "25", 10 to "25", 11 to "25", 12 to "25", 13 to "25",
        14 to "25", 15 to "25", 16 to "20", 17 to "20", 19 to "20")
}

/** M22 转译正本·2ce3db7c(C17 tdbo 打印生活补助表·10 列 33 带·ds1 六扩展带 3-6/16/18
 *  +ds2 单位名带 20)。列全可见(定义 ColGroup 亲读零 Visible=false·gate 零);
 *  七锚格=格级 Visible=false→CellDef hidden=true(R3-R6 L1/R16 L1 rs2/R18 L1 rs2/R20 L1
 *  ·XML 格属性 Extend=1+Visible=false 亲读; R16 前有一空 Value Extend 死格被活锚覆盖
 *  =重复格不编码申报); R18 停保年月 AAA202 实挂 atc90i(ds1 SQL TO_CHAR(atc90i,'YYYYMM')
 *  verbatim·AAA202 键经 ExprEval 大写化命中)。 */
object ReportPilotShbzLayout {

    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "10", null),
        ReportPilotLayout.ColDef(2, null, null),
        ReportPilotLayout.ColDef(3, null, null),
        ReportPilotLayout.ColDef(4, null, null),
        ReportPilotLayout.ColDef(5, "40", null),
        ReportPilotLayout.ColDef(6, "30", null),
        ReportPilotLayout.ColDef(7, "30", null),
        ReportPilotLayout.ColDef(8, "35", null),
        ReportPilotLayout.ColDef(9, "90", null),
        ReportPilotLayout.ColDef(10, "10", null)
    )

    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            ReportPilotLayout.CellDef(1, 10, 1, "农民合同制职工一次性生活补助申领表", null, "1", "1", "18", "1", "0000")),
        2 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 8, 1, "人员基本信息", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        3 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATC900')", null, null, null, null, "0", "0000", hidden = true),
            ReportPilotLayout.CellDef(2, 1, 1, "姓名", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'aac003')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(4, 1, 1, "性别", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'aac004')", null, "1", "1", null, "0", "1010"),
            ReportPilotLayout.CellDef(6, 2, 1, "身份证号", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 2, 1, "=get( 'ds1', 'aac002')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        4 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATC900')", null, null, null, null, "0", "0000", hidden = true),
            ReportPilotLayout.CellDef(2, 1, 1, "户籍性质", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'aac009')", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(4, 1, 1, "学历", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'aac011')", null, "1", "1", null, "0", "0011"),
            ReportPilotLayout.CellDef(6, 2, 1, "手机号码", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 2, 1, "=get( 'ds1', 'AAE005')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        5 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATC900')", null, null, null, null, "0", "0000", hidden = true),
            ReportPilotLayout.CellDef(2, 1, 1, "户籍地址", null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(3, 7, 1, "=get( 'ds1', 'BAB305')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        6 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATC900')", null, null, null, null, "0", "0000", hidden = true),
            ReportPilotLayout.CellDef(2, 1, 1, "居住地址", null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(3, 7, 1, "=get( 'ds1', 'AAE006')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        7 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "借记卡号", null, "1", "1", null, "0", "0011"),
            ReportPilotLayout.CellDef(3, 7, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        8 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 8, 1, "与用人单位解除(终止)劳动关系原因", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        9 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 8, 1, "          (以下为“非本人意愿”)", null, null, "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        10 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 5, 1, "□终止劳动合同       □被用人单位解除劳动合同", null, null, "1", null, "0", "0100"),
            ReportPilotLayout.CellDef(7, 3, 1, "□被用人单位辞退", null, null, "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        11 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 5, 1, "□用人单位提出，与劳动者协商一致解除劳动合同", null, null, "1", null, "0", "0100"),
            ReportPilotLayout.CellDef(7, 3, 1, "□被用人单位开除、除名", null, null, "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        12 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 5, 1, "□因用人单位违反相关规定，劳动者提出解除劳动合同", null, null, "1", null, "0", "0100"),
            ReportPilotLayout.CellDef(7, 3, 1, "□其他非因本人意愿", null, null, "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        13 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000")),
        14 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 8, 1, "          (以下为“本人意愿”)", null, null, "1", null, "0", "0110"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        15 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 8, 1, "□自动离职          □辞职          □其他因本人意愿", null, null, "1", null, "0", "0111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        16 to listOf(
            ReportPilotLayout.CellDef(1, 1, 2, "=select( 'ds1', 'ATC900')", null, null, null, null, "0", "0010", hidden = true),
            ReportPilotLayout.CellDef(2, 1, 1, "组织机构", null, "1", "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(3, 2, 2, "72005222-0", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 2, 1, "统一社会信", null, "1", "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(7, 3, 2, "91330100720052220F", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        17 to listOf(
            ReportPilotLayout.CellDef(2, 1, 1, "代码", null, "1", "1", null, "0", "0111"),
            ReportPilotLayout.CellDef(5, 2, 1, "用代码", null, "1", "1", null, "0", "0111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        18 to listOf(
            ReportPilotLayout.CellDef(1, 1, 2, "=select( 'ds1', 'ATC900')", null, null, null, null, "0", "0010", hidden = true),
            ReportPilotLayout.CellDef(2, 1, 2, "参保年月", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 2, "=get( 'ds1', 'AAA201')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 2, "停保年月", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 2, 2, "=get( 'ds1', 'AAA202')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(7, 2, 1, "解除（终止）劳", null, "1", "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(9, 1, 2, "=get( 'ds1', 'ATC90I')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        19 to listOf(
            ReportPilotLayout.CellDef(7, 2, 1, "动关系时间", null, "1", "1", null, "0", "0111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0011"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        20 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds2', 'ATC900')", null, null, null, null, "0", "0000", hidden = true),
            ReportPilotLayout.CellDef(2, 1, 1, "单位名称", null, "1", "1", null, "0", "1010"),
            ReportPilotLayout.CellDef(3, 7, 1, "=get( 'ds2', 'aaa031')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        21 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "单位联系人", null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(3, 2, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 2, 1, "单位电话", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 3, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        22 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "视作缴费", null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(3, 7, 2, "                年       月至           年      月", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        23 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "时间", null, "1", "1", null, "0", "0011"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        24 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 8, 1, "    以上内容真实有效，并已经本人统一将身份证号码及银行卡信息交由以后进行验证，特", null, null, "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        25 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 8, 1, "此申报。", null, null, "1", null, "0", "0110"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        26 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, "1", null, "0", "0100"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 4, 1, "申请人(或用人单位盖章):", null, null, "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        27 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 3, 1, "          年      月      日", null, null, "1", null, "0", "0011"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        28 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 3, 1, "如不符合条件，申请材料退回方式", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 5, 1, "□自己领取    □快递到付    □不需要退回", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        29 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "收货地址", null, "1", "1", null, "0", "1010"),
            ReportPilotLayout.CellDef(3, 7, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100")),
        30 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "可享月数", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(4, 1, 1, "享受月标准", null, "1", "1", null, "0", "1010"),
            ReportPilotLayout.CellDef(5, 2, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 2, 1, "发放金额", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "1100"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000")),
        31 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "受理人", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, "受理时间", null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(5, 2, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 2, 1, "享受编号", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "0100"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000")),
        32 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "审核人", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(4, 1, 1, "审核时间", null, "1", "1", null, "0", "0011"),
            ReportPilotLayout.CellDef(5, 2, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 2, 1, "审核意见", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "0101"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000")),
        33 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "备注栏", null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(3, 7, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100"))
    )

    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        1 to "40", 3 to "25", 4 to "25", 5 to "25", 6 to "25", 7 to "25", 8 to "25",
        20 to "25", 21 to "25", 28 to "25", 29 to "25", 30 to "25", 31 to "25",
        32 to "25", 33 to "25")
}

/** M22 转译正本·9e445be4(C18 tdbo 打印失业登记证明书·14 列 23 带·十三数据集:
 *  ds1 主行/ds2 停保年月拆分/ds3 工作年数/ds4..ds13 十解除原因√□)。列全可见
 *  (定义 ColGroup 亲读零 Visible=false); R3/R4/R5 L2 锚格=格级 Visible=false
 *  (CellDef hidden=true·Extend √□ 格可见双形亲读); R19 L7 死锚(select ds13 被
 *  L3 cs10 覆盖=死格不编码·申报); R3 L5/L8/L11 同类被覆盖重复格不编码;
 *  R23 L14=空格锚(extract 尾行亲读)。 */
object ReportPilotSydjLayout {

    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, null, null),
        ReportPilotLayout.ColDef(2, "12", null),
        ReportPilotLayout.ColDef(3, "87", null),
        ReportPilotLayout.ColDef(4, "24", null),
        ReportPilotLayout.ColDef(5, "21", null),
        ReportPilotLayout.ColDef(6, "15", null),
        ReportPilotLayout.ColDef(7, "17", null),
        ReportPilotLayout.ColDef(8, "33", null),
        ReportPilotLayout.ColDef(9, "18", null),
        ReportPilotLayout.ColDef(10, null, null),
        ReportPilotLayout.ColDef(11, null, null),
        ReportPilotLayout.ColDef(12, null, null),
        ReportPilotLayout.ColDef(13, "12", null),
        ReportPilotLayout.ColDef(14, null, null)
    )

    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 10, 1, "杭州市失业登记（失业保险缴费）证明书", null, "1", "1", "14", "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        2 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 6, 1, "___________县(市)、区就业管理服务处：", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        3 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=select( 'ds1', 'atc900')", null, null, null, null, "0", "0000", hidden = true),
            ReportPilotLayout.CellDef(3, 1, 1, "    兹有本单位职工", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 3, 1, "=get( 'ds1', 'aac003')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 2, 1, "(身份证号", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 2, 1, "=get( 'ds1', 'aac002')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, "），", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        4 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=select( 'ds2', 'atc900')", null, null, null, null, "0", "0000", hidden = true),
            ReportPilotLayout.CellDef(3, 2, 1, "失业保险费缴费至", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds2', 'aaa202_1')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, "年", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds2', 'aaa202_2')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 5, 1, "月份，在本单位累计缴纳失业保险费", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        5 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=select( 'ds3', 'atc900')", null, null, null, null, "0", "0000", hidden = true),
            ReportPilotLayout.CellDef(3, 1, 1, "时间为", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds3', 'num')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, "年", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds3', 'num2')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 6, 1, "个月。该职工由于以下原因与本单位解除(终", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        6 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 10, 1, "止)劳动关系(请选择其中一项打“√”)：", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        7 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 10, 1, "              (以下为“非因本人意愿”)", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        8 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 4, 1, "    1、终止劳动合同", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds4', 'ATC90K')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        9 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 4, 1, "    2、被用人单位解除劳动合同", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds5', 'ATC90K')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        10 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 8, 1, "    3、用人单位提出，与劳动者协商一致解除劳动合同", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, "=select( 'ds6', 'ATC90K')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        11 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 4, 1, "   4、被用人单位辞退", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds7', 'ATC90K')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        12 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 4, 1, "    5、被用人单位开除、除名", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds8', 'ATC90K')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        13 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 8, 1, "    6、因用人单位违反相关规定,劳动者提出解除劳动合同", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, "=select( 'ds9', 'ATC90K')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        14 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 4, 1, "    7、其他非因本人意愿", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds10', 'ATC90K')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        15 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 10, 1, "              (以下为“因本人意愿”)", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        16 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 4, 1, "    8、劳动者自动离职", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds11', 'ATC90K')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        17 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 4, 1, "    9、劳动者辞职", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds12', 'ATC90K')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        18 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 4, 1, "    10、其他因本人意愿", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds13', 'ATC90K')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        19 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 10, 1, "    根据《实施<中华人民共和国社会保险法>若干规定》(人力社保部第13号)第十三条(内容", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        20 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "见附件),改职工属于(", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, "□", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 3, 1, "非本人意愿、", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, "□", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 3, 1, "因本人意愿）中断就业。特此证明。", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        21 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, "单位(盖章)", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        22 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 2, 1, "      年     月      日", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000")),
        23 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 10, 1, "注:此证明书自解除(终止)劳动关系或劳动争议仲裁裁决、法院审理终结之日起60日内有效。", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000"))
    )

    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        1 to "25", 2 to "20", 3 to "20", 4 to "20", 5 to "20", 6 to "20", 7 to "20",
        8 to "20", 9 to "20", 10 to "20", 11 to "20", 12 to "20", 13 to "20",
        14 to "20", 15 to "20", 16 to "20", 17 to "20", 18 to "20", 19 to "20",
        20 to "20", 21 to "20", 22 to "20", 23 to "20")
}
