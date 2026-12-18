package com.jlrc.rcpq.web

/**
 * 单492 键④ M22 转译正本·02c4dbaa(gzb_syb·省医保工资表打印版)报表定义转译数据。
 * 来源 = 旧库 UNIEAP_REPORT_DEFINE PKID=02c4dbaa-d772-4c0d-9c31-2f829fdf6902(定义 dump
 * work/ddcp492/report_define_02c4dbaa.rdx·逐格底稿 rdx_layout_extract.txt :147-252·
 * CMP 基准 = work/ddcp492/ora_02c4dbaa_202110_{r1,p10}_r1.html 8091 重放实拍·202110 179 行
 * 10 页·合计七枚 748218.45/60078.57/1979.65/14964.36/51951/128973.58/619244.87)。
 * 调用面锚(tdcax_cont.js, 读不受限): :51 doPrint 活态·:505-529(validate 门「请校验必录项!」
 * 半角·PRC_省医保工资表 四参·appCode==-1 alert errMsg·成功支无 alert 无刷新→window.open
 * reportId=02c4dbaa &aae002&aaa030&aaa020={aaa100}&y={aae002.substring(0,4)}&m={substr(4,6)})
 * ——与 jsid_create1(:89 生成工资表·alert+doQuery)=同名双键分立(icon print/user 差异)。
 *
 * 异构要素(逐条申报, 回执 492 对照表):
 * 1. ⭐标题=计算值 `='吉林省彩虹人才开发咨询服务有限公司派遣员工'+$y+'年'+$m+'月'+'工资表'`
 *    verbatim——$y/$m 参数引用形制(引擎 492 新支): single["params"] 伪行承载
 *    (renderGzbSyb 以 URL y/m 参注入, ExprEval $name 分支解析)。
 * 2. ⭐ds1 RM=TO_CHAR(rownum) 旧物理任意序→新 to_char(row_number() OVER (ORDER BY id))
 *    显式 id 序(裁定⑩·277 先例声明分歧族·CMP 行多重集全等)。
 * 3. ⭐合计带无行标 quirk(Row6 c2-c5 四空格 verbatim 保留·裁⑪)+医疗 0.02/房积金 0.07
 *    字面量费率(Row4 c9/c10 verbatim·quirk 申报)。
 * 4. ⭐分页: 定义无显式 Linage→引擎缺省分页(179 行 10 页实拍)=chrome 不复刻单页全量
 *    (788f40a5 同申报·扩展带 5+合计带 6+脚注带 7 旧仅末页渲染→单页自然含)。
 * 5. 边框语义(290 裁定① 恒行): 显式 '0'=无框·2^36=有框·缺席=ON。扩展带全带 1111(fs9);
 *    Row6 c1 与 c2-c5 合计格无 border 属性→全 ON(1111)。
 * 6. col1 Visible=false Width=5=! 恒隐; 可见总宽 30+40+65×9=655pt(产物承载行实拍合)。
 *
 * 数据集(ds SQL verbatim=rdx_datasets_extract.txt, PG 翻写在 ReportPilotController.renderGzbSyb):
 * ds1=TC9W_BP07 十二列(RM 裁⑩); ds2=TO_CHAR(sum(ABP002..008)) 七列(bp07 varchar 列型
 * →sum(nullif)::numeric·alias 照定义字段名 TO_CHAR(SUM(ABP00x)) 供 band6 verbatim 引用)。
 */
object ReportPilotGzbSybLayout {

    /** 12 列(col1 隐·col2=30/col3=40/col4-12=65) */
    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "5", "!"),
        ReportPilotLayout.ColDef(2, "30", null),
        ReportPilotLayout.ColDef(3, "40", null),
        ReportPilotLayout.ColDef(4, "65", null),
        ReportPilotLayout.ColDef(5, "65", null),
        ReportPilotLayout.ColDef(6, "65", null),
        ReportPilotLayout.ColDef(7, "65", null),
        ReportPilotLayout.ColDef(8, "65", null),
        ReportPilotLayout.ColDef(9, "65", null),
        ReportPilotLayout.ColDef(10, "65", null),
        ReportPilotLayout.ColDef(11, "65", null),
        ReportPilotLayout.ColDef(12, "65", null),
    )

    /** 7 行带($y/$m 参数引用标题 verbatim·被覆盖格照录·边框 TLRB 缺席=ON) */
    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            // Row1: 标题带(cs11 计算值 fs14 bold·B=ON 显式余 0)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 11, 1,
                "='吉林省彩虹人才开发咨询服务有限公司派遣员工'+\$y+'年'+\$m+'月'+'工资表'",
                null, "1", "1", "14", "1", "0001"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "1111"),
        ),
        2 to listOf(
            // Row2: 表头一(序号/工号/姓名/基本工资/应发工资 rs3·本月扣款 cs5 跨 7-11·实发工资 rs3)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(2, 1, 3, "序号", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 3, "工号", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 3, "姓名", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 3, "基本工资", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 3, "应发工资", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(7, 5, 1, "本月扣款", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 3, "实发工资", null, "1", "1", "11", "0", "1111"),
        ),
        3 to listOf(
            // Row3: 表头二(养老/失业/医疗/房积金·扣款合计 rs2·2-6/12 被 rs3 占)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, "养老", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, "失业", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, "医疗", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, "房积金", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(11, 1, 2, "扣款合计", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", null, "0", "1111"),
        ),
        4 to listOf(
            // Row4: 表头三(费率 8%/0.3%/0.02 字面量/0.07 字面量 verbatim)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, "8%", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, "0.3%", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, "0.02", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, "0.07", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", null, "0", "1111"),
        ),
        5 to listOf(
            // Row5: 扩展带(c1 ds1 ID 隐主元 Extend·c2-12 get ds1 fs9·RM 裁⑩)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ID')", null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1', 'RM')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'ABPZZZ')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'AAC003')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'ABP001')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'ABP002')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds1', 'ABP003')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, "=get( 'ds1', 'ABP004')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, "=get( 'ds1', 'ABP005')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, "=get( 'ds1', 'ABP006')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(11, 1, 1, "=get( 'ds1', 'ABP007')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, "=get( 'ds1', 'ABP008')", null, "1", "1", "9", "0", "1111"),
        ),
        6 to listOf(
            // Row6: 合计带(c2-c5 空格=无行标 quirk 裁⑪·c6-12 ds2 单行 sum·c11/c12 B=ON 显式)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=select( 'ds2', 'TO_CHAR(SUM(ABP002))')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds2', 'TO_CHAR(SUM(ABP003))')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, "=select( 'ds2', 'TO_CHAR(SUM(ABP004))')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, "=select( 'ds2', 'TO_CHAR(SUM(ABP005))')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, "=select( 'ds2', 'TO_CHAR(SUM(ABP006))')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(11, 1, 1, "=select( 'ds2', 'TO_CHAR(SUM(ABP007))')", null, "1", "1", "9", "0", "1111"),
            ReportPilotLayout.CellDef(12, 1, 1, "=select( 'ds2', 'TO_CHAR(SUM(ABP008))')", null, "1", "1", "9", "0", "1111"),
        ),
        7 to listOf(
            // Row7: 脚注带(制表：董健平 cs11 跨 11-12·c2-c10 T=ON 余 0)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", "11", "0", "1000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", "11", "0", "1000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", "11", "0", "1000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", "11", "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", "11", "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", "11", "0", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", "11", "0", "1000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", "11", "0", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", "11", "0", "1000"),
            ReportPilotLayout.CellDef(11, 2, 1, "制表：董健平", null, "1", "1", "11", "0", "1000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", "11", "0", "1000"),
        ),
    )

    /** 行高(Row1=30·Rows2-7=20 定义 Height verbatim) */
    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        1 to "30", 2 to "20", 3 to "20", 4 to "20", 5 to "20", 6 to "20", 7 to "20")
}
