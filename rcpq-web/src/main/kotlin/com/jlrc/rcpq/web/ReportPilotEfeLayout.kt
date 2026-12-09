package com.jlrc.rcpq.web

/**
 * 289 批 M22 转译正本·efe54027(tddx/tddy 员工经济补偿金清单)报表定义转译数据。
 * 来源 = CCRCPQU33.UNIEAP_REPORT_DEFINE PKID=efe54027-32fb-4df1-9af0-cd2e6c779d4d
 * (定义 XML dump 85,602B = work/ddcp285/efe54027_report_define.xml·布局模型
 * work/ddcp289/efe54027_layout_model.json)。
 *
 * ⚠️ 申报更正: 285 回执称「efe54027 已一次性转译备样在档(ReportPilotLayout.gen.kt)」失实——
 * gen.kt 实为 bdeb761c 专属转译件(work/ddcp285 亲读证实, 本文件头即原始考据), 本批从头转译。
 *
 * 与 bdeb761c 的异构要素(逐条申报, 见回执 290 对照表):
 * 1. ColGroup 7 列(宽 10/35/80/80/80/120/12)·首列 Visible=false(=! 恒隐)·无 Decode 计数列门
 *    (bdeb=95 列+ATC93W 族门); 引擎对隐列收缩跨距(colspan 收缩)已支持, 零扩展。
 * 2. 行带 9 带 63 格(<Text> 元素形·bdeb=12 带 1140 格 <Cell> 形)·无行门(bdeb=ds8 两行门)。
 * 3. 扩展带=带 4(ds2 select 主格在隐列 1·Extend=1, 从格 LeftMaster=A4)随 ds2 逐行展开;
 *    bdeb 扩展带=带 6(ds1)。ds2 空时整带不渲染(引擎 Extend 0 实例语义·与 bdeb 空带渲染
 *    一次的旧实现不同, expandEmpty 声明面)。
 * 4. 新表达式形制两枚: SeqNum()(扩展带内行序号 1..N·bdeb 无此形)与
 *    ToString(now(),'yyyy.MM.dd')(渲染时点服务端日期·与 ds2 SJ=to_char(current_date) 同族)。
 * 5. 合计带=带 5(ds3 SUM 三列·TO_CHAR 剥尾零→normVal 同形, 285 ds9 先例); 单位名=带 2
 *    (ds1 tb93.atb931); 经办人=带 7(ds4 aae119·rownum='1'→LIMIT 1 任意行, 285 ds10 先例)。
 * 6. ⭐边框语义精化(本批 CMP L2 实证): 引擎边框属性缺席=默认有框(默认网格), 显式 '0'=无框,
 *    68719476736(2^36)=有框——efe54027 格属性稀疏(如主网格带四边属性全缺席而旧产物四边框
 *    全在), 按"缺席=ON"重推 21 渲染格与旧产物逐格吻合; bdeb761c 格属性全显式(1140 格四边
 *    属性齐)故未触此面, bdeb 转译不受影响(287 CMP 复拍逐字节等复证)。
 *
 * 转译规则(与 bdeb761c 同法): FormatPattern '0.00'=fmt; FontStyle '1'=bold;
 * HoriAlign 1=center/2=right/缺席=left; VertAlign 1=center/缺席=top; FontSize 缺席=引擎默认 9pt。
 */
object ReportPilotEfeLayout {

    /** 7 列(定义 Width 原值 pt·首列 ! 恒隐) */
    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "10", "!"),
        ReportPilotLayout.ColDef(2, "35", null),
        ReportPilotLayout.ColDef(3, "80", null),
        ReportPilotLayout.ColDef(4, "80", null),
        ReportPilotLayout.ColDef(5, "80", null),
        ReportPilotLayout.ColDef(6, "120", null),
        ReportPilotLayout.ColDef(7, "12", null),
    )

    /** 9 行带 63 格(l/cs/rs/表达式·字面量/fmt/ha/va/fs/bold/边框 TLRB·规则见头注 6) */
    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            // 行1: 标题带(T(1,2) cs=5 跨列 2-6; (1,3)-(1,6) 被 colspan 覆盖不渲染)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 5, 1, "员工经济补偿金清单", null, "1", "1", "14", "1", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
        2 to listOf(
            // 行2: 单位名带(T(2,3) cs=4 跨列 3-6=ds1 atb931; (2,4)-(2,6) 被覆盖不渲染)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 1, 1, "单位：", null, null, "1", "10", "1", "0001"),
            ReportPilotLayout.CellDef(3, 4, 1, "=select( 'ds1', 'ATB931')", null, null, "1", "10", "0", "0001"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
        3 to listOf(
            // 行3: 表头带(主网格区: 边框属性仅 Top 在册→四边全框=缺席默认面)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(2, 1, 1, "序号", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, "姓名", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "经济补偿金", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "管理费", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "总计", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0100"),
        ),
        4 to listOf(
            // 行4: 扩展带(隐列 1=select 主格·SeqNum/AAC003/ATD043/ATB90A/ATD047 随 ds2 逐行;
            // 数据格边框属性全缺席→四边全框, 与表头/合计同号=旧 u_r05 一类)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds2', 'ATD040')", null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(2, 1, 1, "=SeqNum()", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds2', 'AAC003')", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds2', 'ATD043')", "0.00", "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds2', 'ATB90A')", "0.00", "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds2', 'ATD047')", "0.00", "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0100"),
        ),
        5 to listOf(
            // 行5: 合计带(ds3 SUM 三列·边框同主网格区缺席默认)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(2, 1, 1, "合计", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=select( 'ds3', 'ATD043')", "0.00", "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "=select( 'ds3', 'ATB90A')", "0.00", "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=select( 'ds3', 'ATD047')", "0.00", "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0100"),
        ),
        6 to listOf(
            // 行6: 空隔带(四边显式 0 唯 Top=2^36→仅上框线)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, "10", "0", "1000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, "10", "0", "1000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, "10", "0", "1000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, "10", "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, "10", "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
        7 to listOf(
            // 行7: 制表/审核带(ds4 aae119 经办人·四边显式 0=无框)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 1, 1, "制表：", null, null, "1", "10", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, "=select( 'ds4', 'AAE119')", null, "2", "1", "10", "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, "审核：", null, "2", "1", "10", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, "1", "10", "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, "10", "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
        8 to listOf(
            // 行8: 落款带(公司名居中)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, "杭州江南人才服务有限公司", null, "1", "1", "10", "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
        9 to listOf(
            // 行9: 日期带(ToString(now(),'yyyy.MM.dd') 渲染时点)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, "=ToString(now(),'yyyy.MM.dd')", null, "1", "1", "10", "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
    )

    /** 行高 pt(定义未给=引擎默认 15) */
    val ROW_HEIGHTS: Map<Int, String> = mapOf(1 to "30", 2 to "20", 3 to "20", 4 to "20", 5 to "20")
}
