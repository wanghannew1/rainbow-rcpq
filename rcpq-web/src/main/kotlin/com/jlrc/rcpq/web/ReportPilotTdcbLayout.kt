package com.jlrc.rcpq.web

/**
 * 单548 键③ M22 转译正本·c1bd90e4(tdcb 减员申报表/参加社会保险单位减少人员申报表)定义转译。
 * 来源 = 旧库 UNIEAP_REPORT_DEFINE PKID=c1bd90e4-71c7-4f49-93b8-272819e74fff(定义 dump
 * work/ddcp548/report_define_c1bd90e4.xml·85313B EXACT MATCH·逐格底稿
 * rdx_layout_extract.txt/rdx_layout_extract.py Property 键值形解析)。
 * 调用面锚(tdcb_cont.js, 读不受限): doPrint :171-183 活态(:22 connect jsid_export1·仅户头门
 * 「请先选择险金户头名称!」半角 :174-176·tc9wStore_query 行0 取 aaa030/aae002 两参·window.open
 * Report-ResultAction.do?reportId=c1bd90e4…&aaa030&aae002 直开无 PRC 前置); doExport1
 * :184-201 死函数(:19 connect 已注释=不搬申报件·其 8 列 hql 与本报表 ds1 列集同源=被
 * 报表引擎吸收形); doExport3 无关。
 *
 * 结构: ColGroup 10 列·11 行带(标题/单位代码/单位名称+申报时间/表头两行(rs2 九列)/扩展数据
 * 带(Row6)/空隔带(Row7)/签注行(Row8)/空带(Row9)/说明两行(Row10-11)·Properties Linage=-1
 * 无 Parameters(两参 $aae002/$aaa030 由 dataset SQL $引用承载·旧 doPrint para 同形))。
 *
 * 与 d5506e60(547 同模板族)的异构要素+quirk 申报(回执 606 对照表):
 * 1. ⭐写死值四处 verbatim 照录(与 tdca 同值=模板复制残留族): R2C4='0301000484'(单位代码)/
 *    R8C4='张英'(单位负责人)/R8C6='张洪山'(单位经办人)/R8C8='85611172'(联系电话)——
 *    定义在册产物照显=新端同面(申报件)。
 * 2. ⭐ds3 报增条件复制残留照录: ds3=「select AAE019 from Tc9w where atc9w8='1' and
 *    atc9w1='1' and aae002=$.. and aaa030=$.. and rownum='1'」——减员表签注「社保经办人」
 *    却查报增(atc9w8='1' and atc9w1='1')数据=模板制作者从增员表复制未改条件, 旧产物照显
 *    报增批次的经办人(恒行10 回源实文 verbatim·PG 翻写同条件零改)。
 * 3. ds1 order by RM=ROWNUM 别名序: 旧 ROWNUM 排序前赋值物理序→新 row_number() OVER
 *    (ORDER BY atc9w0) 排序后连续序(GZB 02c4dbaa 裁定⑩/547 同族分歧申报)。
 *    ds1 10 列: RM/ATC9W0/AAC001/AAC003/AAC002/ABP106/ABP002/ABP203/ABP201/ABP011。
 * 4. R6C1 主元格 =select( 'ds1', 'ATC9W0')(select 单值取首行·非逐行 get)+col1 恒隐
 *    (! gate·ColGroup Visible=false)=可见面无此列·照录定义(788/547 同形族)。
 * 5. R6C2(RM 序号)fmt="0"(FormatPattern=0/FormatType=1·数值族); 其余取数列 PG 侧
 *    varchar(psql 实拍)→fmt=null(492 课)。
 * 6. ⭐边框转译两分规则(547 对拍学得·机械可执行): 显式 '0'=无框·显式 68719476736(2^36)=
 *    有框·缺席分态——普通格缺席=有框(引擎默认样式·R7 顶框/R6C1 右框实证)·LeftMaster=A6
 *    扩展带格缺席=无框(R6C2-C10 五格实证=tdca band6 同判)·TLRB 位序(CSS 发射序 left,top,
 *    right,bottom·290 裁定①)。伴随格(被 cs 主格覆盖)=renderGrid c+=cs 跳过不进产物
 *    (colspan 吸收·边框/值均无效)→照底稿机械直译(缺席=有)置值不改视觉。
 * 7. R3C10 lm=I3 横向伴随格: ds2 单行数据集恒一实例·伴随格永不扩展=普通空格转译(照录
 *    申报·547 quirk 6 同形); R6 全行 lm=A6=纵向扩展带行主元(扩展带 band 键承载)。
 * 8. 跨格覆盖照录不渲染(occupied 收缩): R3C4 cs=3 覆盖 C5-C7·R10/R11 C3 cs=8 覆盖
 *    C4-C10(492 c3 副标题/547 quirk 7 同形族)。
 * 9. Row7/Row9 无 Height=引擎缺省 15pt(492/547 同族·ROW_HEIGHTS 只列在册行)。
 * 10. R8 签注行全带显式无框(B[0000]×10·与 tdca R8 缺省混合形异=本定义全显式 0 verbatim
 *     照录·机械直译零编辑)。
 *
 * 数据集(ds SQL verbatim=dump, PG 翻写在 ReportPilotController.renderTdcbJysb):
 * ds1=tc9w 10 列 where atc9w1='3' and atc9w8='3' and aae002=$aae002 and aaa030=$aaa030
 *     order by RM(⭐atc9w8='3'=减员批次·与 ds3 报增条件 quirk 2 对照);
 * ds2=sysdate 填报日期(AAE001=年月日串+sj=yyyy-mm-dd·sj 无引用格照录)→now() 同形(492 裁⑤)
 *     ·旧 substr(...,0,4) Oracle 0 起点归一 1(449 课·547 同申报);
 * ds3=AAE019 首行(rownum='1' 字符串比较 quirk=Oracle 隐式转换实义首行→LIMIT 1 同义·547 同形)。
 */
object ReportPilotTdcbLayout {

    /** 10 列(col1=! 恒隐·col3/4/7/8 定义缺席=引擎缺省 60pt 照录·492 申报 4 同法) */
    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "40", "!"),
        ReportPilotLayout.ColDef(2, "33", null),
        ReportPilotLayout.ColDef(3, "60", null),
        ReportPilotLayout.ColDef(4, "60", null),
        ReportPilotLayout.ColDef(5, "90", null),
        ReportPilotLayout.ColDef(6, "40", null),
        ReportPilotLayout.ColDef(7, "60", null),
        ReportPilotLayout.ColDef(8, "60", null),
        ReportPilotLayout.ColDef(9, "80", null),
        ReportPilotLayout.ColDef(10, "80", null),
    )

    /** 11 行带(l/cs/rs/值·表达式/fmt/ha/va/fs/bold/边框 TLRB(两分规则见 KDoc 6)) */
    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            // Row1 H35: 标题带(c2 cs=9 fs18·c3-5 底边显式无框·c6-10 缺席=有框)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 9, 1, "参加社会保险单位减少人员申报表", null, "1", "1", "18", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "1111"),
        ),
        2 to listOf(
            // Row2 H25: 单位代码带(c2 cs=2 标签+c4 cs=2 写死值 quirk 1·c3/c5 伴随格=colspan 吸收)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 2, 1, "单位代码：", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0101"),
            ReportPilotLayout.CellDef(4, 2, 1, "0301000484", null, "0", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "0000"),
        ),
        3 to listOf(
            // Row3 H25: 单位名称（公章）+申报时间(ds2 AAE001·c10 lm=I3 伴随格 quirk 7·
            // c4 cs=3 覆盖 C5-C7 伴随格 quirk 8)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 2, 1, "单位名称：（公章）", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0101"),
            ReportPilotLayout.CellDef(4, 3, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, "申报时间：", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, "=select( 'ds2', 'AAE001')", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "0001"),
        ),
        4 to listOf(
            // Row4 H20: 表头一(九列 rs2 fs10·c1 右边框显式有)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 2, "序号", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 2, "个人编号", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 2, "姓名", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 2, "证件号码", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 2, "性别", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 2, "出生年月", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 2, "缴费截止年月", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 2, "减少原因", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 2, "备注", null, "1", "1", "10", "0", "1111"),
        ),
        5 to listOf(
            // Row5 H18: 表头二(被 rs2 占照录 quirk 8·c2 右边框显式有·c3-10 左右边框显式有)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "1111"),
        ),
        6 to listOf(
            // Row6 H20: 扩展数据带(c1 隐主元 select ATC9W0 quirk 4·c2 RM fmt0 quirk 5·
            // c2-10 lm=A6 扩展带行主元 quirk 7·边框 lmA6 缺席=无框两分规则 quirk 6)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATC9W0')", null, "1", "1", null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1', 'RM')", "0", "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'AAC001')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'AAC003')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'AAC002')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'ABP106')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds1', 'ABP002')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, "=get( 'ds1', 'ABP203')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(9, 1, 1, "=get( 'ds1', 'ABP201')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, "=get( 'ds1', 'ABP011')", null, "1", "1", null, "0", "1010"),
        ),
        7 to listOf(
            // Row7 缺省高: 空隔带(顶框缺席=有框·余显式 0)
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
        ),
        8 to listOf(
            // Row8 H25: 签注带(张英/张洪山/85611172 写死 quirk 1·社保经办人=ds3 AAE019·
            // 全带显式无框 quirk 10·c2 cs=2 标签)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 2, 1, "单位负责人：", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, "张英", null, "0", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, "单位经办人：", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, "张洪山", null, "0", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "联系电话：", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, "85611172", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, "社保经办人 ：", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, "=select( 'ds3', 'AAE019')", null, "1", "1", null, "0", "0000"),
        ),
        9 to listOf(
            // Row9 缺省高: 空带(全带显式无框·ha/va 缺席照录)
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
        ),
        10 to listOf(
            // Row10 H18: 说明一带(c2 说明：+c3 cs=8 说明文本 verbatim·c4-10 伴随格 quirk 8·
            // c1/c3 ha 缺席照录)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "说明：", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 8, 1,
                "“减少原因”栏内填写解除劳动关系、调出、在职转退休、自动离职、参军、上学、转财政拨款单位、服刑、破产解除关系、",
                null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0011"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0011"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0011"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0011"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0011"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0011"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0011"),
        ),
        11 to listOf(
            // Row11 H18: 说明二带(c3 cs=8 续文本·c4-10 伴随格=缺席机械直译 quirk 6/8)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 8, 1, "转制解除关系、下岗出站、其他。", null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1111"),
        ),
    )

    /** 行高(定义 Height pt; Row7/Row9 缺席=引擎缺省 15pt·492/547 同族) */
    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        1 to "35", 2 to "25", 3 to "25", 4 to "20", 5 to "18", 6 to "20",
        8 to "25", 10 to "18", 11 to "18")
}
