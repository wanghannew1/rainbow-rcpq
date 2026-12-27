package com.jlrc.rcpq.web

/**
 * 单547 键③ M22 转译正本·d5506e60(tdca 增员申报表/参加社会保险单位增加人员申报表)定义转译。
 * 来源 = 旧库 UNIEAP_REPORT_DEFINE PKID=d5506e60-c25d-43ab-abbb-99214de8a71b(定义 dump
 * work/ddcp547/report_define_d5506e60.xml·142907B EXACT MATCH·逐格底稿 rdx_layout_extract.txt)。
 * 调用面锚(tdca_cont.js, 读不受限): doPrint :393-408(户头门「请先选择险金户头名称!」半角
 * :398·window.open Report-ResultAction.do?reportId=d5506e60…&aaa030&aae002); connect :22
 * 注释「导出续保报盘」=陈旧转述(铁律10 线索非依据·doPrint 实文=增员申报表打印);
 * :23 doExport2 connect 已注释=死函数不搬(申报件)。
 *
 * 结构: A4 纵向 210×297·ColGroup 16 列·13 行带(标题/单位代码/单位名称+申报时间/表头两行
 * (rs2+月缴费工资拆年度·金额子列)/扩展数据带(Row6)/空隔带(Row7)/签注行(Row8)/空带(Row9)/
 * 说明四行(Row10-13)·Parameters 两参 aae002/aaa030(旧 doPrint para 同形))。
 *
 * 与 788f40a5(492)的异构要素+quirk 申报(回执 605 对照表):
 * 1. ⭐写死值四处 verbatim 照录: R2C4='0301000484'(单位代码)/R8C4='张英'(单位负责人)/
 *    R8C6='张洪山'(单位经办人)/R8C10='85611172'(联系电话)——模板制作者示例数据固化在
 *    定义内, 非参数非表达式, 旧产物照显=新端同面(申报件「定义在册产物照显」族)。
 * 2. R6C1 主元格 =select( 'ds1', 'ATC9W0')(select 单值取首行·非逐行 get)+col1 恒隐
 *    (! gate)=可见面无此列·照录定义(788 c1 BAZ001 同形族)。
 * 3. ABP109 两列复用: C9「参保时间」与 C14「本次参保时间」同取 ds1.ABP109 verbatim。
 * 4. R6C2(RM 序号)fmt="0"(FormatPattern=0/FormatType=1·数值族); 其余可见取数列
 *    abp102/abp203 工资列 PG 侧 varchar(psql 实拍)→fmt=null 与「fmt 只施数值型」(492
 *    手烟 CMP 课)自洽, 定义侧两格亦无 FormatPattern(verbatim)。
 * 5. 边框语义(290 裁定① 恒行): 显式 '0'=无框·68719476736(2^36)=有框·缺席=默认有框。
 * 6. LeftMaster=N3/N8 横向伴随格(R3C15/16·R8C16): ds2/ds3 单行数据集恒一实例·伴随格
 *    永不扩展=普通空格转译(照录申报); A6(Row6 全行)=纵向扩展带行主元(扩展带 band 键承载)。
 * 7. 跨格覆盖照录不渲染(occupied 收缩): R4C12 被「月缴费工资」C11 cs=2 覆盖·R10-13
 *    C4-C16 被说明 cs=14 覆盖(492 c3 副标题同形族)。
 * 8. Row7/Row9 无 Height=引擎缺省 15pt(492 同族·ROW_HEIGHTS 只列在册行)。
 *
 * 数据集(ds SQL verbatim=dump :3113/:3165/:3181, PG 翻写在 ReportPilotController.renderTdcaZysb):
 * ds1=tc9w 14 列 where atc9w8='1' and atc9w1='1' and aae002=$aae002 and aaa030=$aaa030
 *     order by atc9w0(RM=旧 ROWNUM 排序前赋值物理序→新 row_number() OVER (ORDER BY
 *     atc9w0) 显式连续序·GZB 02c4dbaa 裁定⑩同族分歧申报);
 * ds2=sysdate 填报日期(年月日 AAE001+yyyy-mm-dd sj)→now() 同形(492 裁⑤);
 * ds3=AAE019 首行(rownum='1' 字符串比较 quirk=Oracle 隐式转换实义首行→LIMIT 1 同义)。
 */
object ReportPilotTdcaLayout {

    /** 16 列(col1=! 恒隐·col3/4/7-13/15/16 定义缺席=引擎缺省 60pt 照录·492 申报 4 同法) */
    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "40", "!"),
        ReportPilotLayout.ColDef(2, "33", null),
        ReportPilotLayout.ColDef(3, "60", null),
        ReportPilotLayout.ColDef(4, "60", null),
        ReportPilotLayout.ColDef(5, "90", null),
        ReportPilotLayout.ColDef(6, "40", null),
        ReportPilotLayout.ColDef(7, "60", null),
        ReportPilotLayout.ColDef(8, "60", null),
        ReportPilotLayout.ColDef(9, "60", null),
        ReportPilotLayout.ColDef(10, "60", null),
        ReportPilotLayout.ColDef(11, "60", null),
        ReportPilotLayout.ColDef(12, "60", null),
        ReportPilotLayout.ColDef(13, "60", null),
        ReportPilotLayout.ColDef(14, "75", null),
        ReportPilotLayout.ColDef(15, "60", null),
        ReportPilotLayout.ColDef(16, "60", null),
    )

    /** 13 行带(l/cs/rs/值·表达式/fmt/ha/va/fs/bold/边框 TLRB('1'=on·显式0=无框·缺席=ON)) */
    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            // Row1 H35: 标题带(c2 cs=15 fs18·全带显式无框)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 15, 1, "参加社会保险单位增加人员申报表", null, "1", "1", "18", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, "1", "1", null, "0", "1111"),
        ),
        2 to listOf(
            // Row2 H25: 单位代码带(c2 cs=2 标签+c4 cs=2 写死值 quirk 1·c3 底边有框下划线承载)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 2, 1, "单位代码：", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1011"),
            ReportPilotLayout.CellDef(4, 2, 1, "0301000484", null, "0", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, "1", "1", null, "0", "0000"),
        ),
        3 to listOf(
            // Row3 H25: 单位名称（公章）+申报时间(ds2 AAE001 扩展·c15/16 lm=N3 伴随格 quirk 6)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 2, 1, "单位名称：（公章）", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1011"),
            ReportPilotLayout.CellDef(4, 3, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(13, 1, 1, "申报时间：", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(14, 1, 1, "=select( 'ds2', 'AAE001')", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, "1", "1", null, "0", "0001"),
        ),
        4 to listOf(
            // Row4 H20: 表头一(序号/个人编号/姓名/证件号码/性别/户籍性质/参工时间/参保时间/岗位
            // rs2·月缴费工资 cs2 跨 c11-12(quirk 7 c12 照录)·增加类型/本次参保时间/参保人签名/备注 rs2)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 2, "序号", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 2, "个人编号", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 2, "姓名", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 2, "证件号码", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 2, "性别", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 2, "户籍性质", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 2, "参工时间", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 2, "参保时间", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 2, "岗位", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(11, 2, 1, "月缴费工资", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(13, 1, 2, "增加类型", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(14, 1, 2, "本次参保时间", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(15, 1, 2, "参保人签名", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(16, 1, 2, "备注", null, "1", "1", "10", "0", "1111"),
        ),
        5 to listOf(
            // Row5 H18: 表头二(月缴费工资子列 年度/金额（元）·c2-10/c13-16 被 rs2 占照录)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(11, 1, 1, "年度", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, "金额（元）", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, null, null, null, "0", "1111"),
        ),
        6 to listOf(
            // Row6 H20: 扩展数据带(c1 隐主元 select ATC9W0 quirk 2·c2 RM fmt0 quirk 3/4·
            // c3-14 get ds1·c15/16 空格(参保人签名/备注留空)·ABP109 两列复用 quirk 3)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATC9W0')", null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1', 'RM')", "0", "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'AAC001')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'AAC003')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'AAC002')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'ABP003')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds1', 'ABP107')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, "=get( 'ds1', 'ABP108')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(9, 1, 1, "=get( 'ds1', 'ABP109')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, "=get( 'ds1', 'ABP104')", null, "1", "1", null, "0", "1010"),
            ReportPilotLayout.CellDef(11, 1, 1, "=get( 'ds1', 'ABP203')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, "=get( 'ds1', 'ABP102')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(13, 1, 1, "=get( 'ds1', 'ABP00B')", null, "1", "1", null, "0", "1100"),
            ReportPilotLayout.CellDef(14, 1, 1, "=get( 'ds1', 'ABP109')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, "1", "1", null, "0", "1000"),
        ),
        7 to listOf(
            // Row7 缺省高: 空隔带(T 显式 0→on 缺席·余显式 0)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, "1", "1", null, "0", "1000"),
        ),
        8 to listOf(
            // Row8 H25: 签注带(单位负责人 张英/单位经办人 张洪山/联系电话 85611172 写死 quirk 1·
            // 社保经办人=ds3 AAE019 扩展 cs2)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 2, 1, "单位负责人：", null, "1", "1", "10", "1", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "张英", null, "0", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, "单位经办人：", null, "1", "1", "10", "1", "0000"),
            ReportPilotLayout.CellDef(6, 2, 1, "张洪山", null, "0", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, "联系电话：", null, "1", "1", null, "1", "0000"),
            ReportPilotLayout.CellDef(10, 2, 1, "85611172", null, "0", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", "10", "1", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, "社保经办人：", null, "1", "1", null, "1", "0000"),
            ReportPilotLayout.CellDef(14, 2, 1, "=select( 'ds3', 'AAE019')", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, "1", "1", null, "0", "1100"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, "1", "1", null, "0", "0000"),
        ),
        9 to listOf(
            // Row9 缺省高: 空带(全带显式无框)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, "1", "1", null, "0", "0000"),
        ),
        10 to listOf(
            // Row10 H18: 说明一带(c2 说明：+c3 cs14 说明文本 verbatim·c4-16 被覆盖照录 quirk 7)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "说明：", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 14, 1,
                "1.此表使用黑色或蓝色水笔如实填报,须经参保人员签字确认，不得涂改。如有虚报，填报单位或个人要承担由此引起的法律责任。",
                null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, null, null, null, "0", "1111"),
        ),
        11 to listOf(
            // Row11 H18: 说明二带
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 14, 1,
                "2.户籍性质栏填写“非农”、“农业”、“外籍”等；岗位栏根据实际用工情况填写“工人岗”或“管理岗”。",
                null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, null, null, null, "0", "1010"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, null, null, null, "0", "1010"),
        ),
        12 to listOf(
            // Row12 H18: 说明三带(ha=0 左对齐 verbatim)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 14, 1,
                "3.涉及补交历年保险费的,月缴费工资需逐年填写。",
                null, "0", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, null, null, null, "0", "1110"),
        ),
        13 to listOf(
            // Row13 H18: 说明四带(c4-16 顶边 on 照录)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 14, 1,
                "4.法人参保时间应以单位成立之日为准，职工参保时间应以劳动合同起始时间为准。",
                null, "0", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, "1", "1", null, "0", "1000"),
        ),
    )

    /** 行高(定义 Height pt; Row7/Row9 缺席=引擎缺省 15pt·492 同族) */
    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        1 to "35", 2 to "25", 3 to "25", 4 to "20", 5 to "18", 6 to "20",
        8 to "25", 10 to "18", 11 to "18", 12 to "18", 13 to "18")
}
